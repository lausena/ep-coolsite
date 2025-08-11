# Bind to port 8080 (App Platform standard)
bind = "0.0.0.0:8080"

# Worker processes for handling requests
workers = 2

# Timeout settings
timeout = 120
keepalive = 5

# Logging
loglevel = "info"
accesslog = "-"
errorlog = "-"