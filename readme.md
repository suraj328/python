<!-- starting python server -->

venv\Scripts\activate
python manage.py runserver

 <!-- for migration -->
first create model than this,
python manage.py makemigrations api --name create_vendor_model

<!-- for migrating all -->
python manage.py migrate api
python manage.py migrate api zero  //Undo migration


<!-- def update(self, instance, validated_data):
    password = validated_data.pop('password', None)
    for attr, value in validated_data.items():
        setattr(instance, attr, value)
    if password:
        instance.password = make_password(password)  # only hash when new password is provided
    instance.save()
    return instance -->