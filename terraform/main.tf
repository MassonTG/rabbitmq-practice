provider "aws" {
  region = var.aws_region
}
resource "aws_security_group" "rabbitmq_sg" {
  name        = "${var.project_name}-sg"
  description = "Allow traffic for rabbitmq + monitoring"
  
  ingress {
    from_port   = 22
    to_port     = 22
    protocol    = "tcp"
    cidr_blocks = ["0.0.0.0/0"]
  }
  ingress {
    from_port   = 5672
    to_port     = 5672
    protocol    = "tcp"
    cidr_blocks = ["0.0.0.0/0"]
  }
  ingress {
    from_port   = 15672
    to_port     = 15672
    protocol    = "tcp"
    cidr_blocks = ["0.0.0.0/0"]
  }
  
  egress {
    from_port   = 0
    to_port     = 0
    protocol    = "-1"
    cidr_blocks = ["0.0.0.0/0"]
  }
  tags = {
    Name    = "${var.project_name}-sg"
    Project = var.project_name
  }
}
resource "aws_instance" "rabbitmq" {
  ami                    = "ami-0c7217cdde317cfec"
  instance_type          = var.instance_type
  key_name               = var.key_name
  vpc_security_group_ids = [aws_security_group.rabbitmq_sg.id]
  user_data = <<-EOF
    #!/bin/bash
    apt-get update -y
    apt-get install -y rabbitmq-server
    systemctl start rabbitmq-server
    systemctl enable rabbitmq-server
    rabbitmq-plugins enable rabbitmq_management
    rabbitmqctl add_user admin admin123
    rabbitmqctl set_user_tags admin administrator
    rabbitmqctl set_permissions -p / admin ".*" ".*" ".*"
  EOF
  root_block_device {
    volume_size = 20
  }
  tags = {
    Name    = "${var.project_name}-server"
    Project = var.project_name
  }
}