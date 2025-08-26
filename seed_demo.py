from . import models

def run(db):
    # Add DEMO CRM leads if none exist
    if not db.query(models.CRMLead).first():
        db.add(models.CRMLead(name="DEMO - Cafe West Perth", stage="Potential"))
        db.add(models.CRMLead(name="DEMO - Office Fitout Osborne Park", stage="Quoted"))
        db.commit()
    # Add DEMO Warranty record if none exist
    if not db.query(models.Warranty).first():
        db.add(models.Warranty(
            customer_name="DEMO - John Doe",
            tap_serial="DEMO-TAP-12345",
            boiler_serial="DEMO-BOILER-67890",
            chiller_serial="DEMO-CHILLER-24680",
            status="Pending Review"
        ))
        db.commit()
