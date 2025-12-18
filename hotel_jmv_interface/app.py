from flask import Flask
from config import Config
from routes.main_routes import main_bp
from routes.room_routes import room_bp
from routes.reservation_routes import res_bp
from routes.guest_routes import guest_bp
from routes.admin_routes import admin_bp
from routes.finance_routes import finance_bp
from routes.service_routes import service_bp
from routes.event_routes import event_bp
from routes.supplier_routes import supplier_bp
from routes.marketing_routes import mkt_bp
from routes.incident_routes import inc_bp
from routes.extra_routes import extra_bp

app = Flask(__name__)
app.config.from_object(Config)

app.register_blueprint(main_bp)
app.register_blueprint(room_bp)
app.register_blueprint(res_bp)
app.register_blueprint(guest_bp)
app.register_blueprint(admin_bp)
app.register_blueprint(finance_bp)
app.register_blueprint(service_bp)
app.register_blueprint(event_bp)      
app.register_blueprint(supplier_bp)   
app.register_blueprint(mkt_bp)
app.register_blueprint(inc_bp)
app.register_blueprint(extra_bp)

if __name__ == '__main__':
    print("---------------------------------------")
    print(" HOTEL JMV 5.0 - SYSTEM RUNNING        ")
    print("---------------------------------------")
    app.run(debug=True)