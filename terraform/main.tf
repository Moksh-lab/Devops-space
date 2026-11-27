# Latest Ubuntu 22.04 LTS AMI automatically find karein
data "aws_ami" "ubuntu" {
  most_recent = true
  owners      = ["099720109477"] # Canonical official Ubuntu owner ID

  filter {
    name   = "name"
    values = ["ubuntu/images/hvm-ssd/ubuntu-jammy-22.04-amd64-server-*"]
  }

  filter {
    name   = "virtualization-type"
    values = ["hvm"]
  }
}

# EC2 Instance (Free Tier eligible with permanent 2GB swap, K3s & Helm)
resource "aws_instance" "devpulse_server" {
  ami                         = data.aws_ami.ubuntu.id
  instance_type               = var.instance_type
  vpc_security_group_ids      = [aws_security_group.devpulse_sg.id]
  iam_instance_profile        = aws_iam_instance_profile.ec2_profile.name
  user_data_replace_on_change = true

  # 20GB Root Volume (AWS Free Tier gives 30GB free)
  root_block_device {
    volume_size = 20
    volume_type = "gp3"
  }

  # Cloud-init script: Permanent 2GB Swap + AWS CLI + K3s + Helm
  user_data = <<-EOF
              #!/bin/bash
              set -e

              # 1. Permanent 2GB Swap Memory (Prevents OOM crashes on 1GB RAM)
              fallocate -l 2G /swapfile
              chmod 600 /swapfile
              mkswap /swapfile
              swapon /swapfile
              echo '/swapfile none swap sw 0 0' >> /etc/fstab

              # 2. Install Basic Tools & AWS CLI
              apt-get update -y
              apt-get install -y curl git awscli

              # 3. Install Lightweight K3s (Traefik disabled to save RAM, readable kubeconfig)
              curl -sfL https://get.k3s.io | INSTALL_K3S_EXEC="--disable=traefik --write-kubeconfig-mode 644" sh -

              # 4. Set KUBECONFIG permanently for ubuntu & root users
              echo 'export KUBECONFIG=/etc/rancher/k3s/k3s.yaml' >> /home/ubuntu/.bashrc
              echo 'export KUBECONFIG=/etc/rancher/k3s/k3s.yaml' >> /root/.bashrc

              # 5. Install Helm 3
              curl -fsSL https://raw.githubusercontent.com/helm/helm/main/scripts/get-helm-3 | bash
              EOF

  tags = {
    Name    = "${var.project_name}-server"
    Project = var.project_name
  }
}
