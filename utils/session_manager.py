class SessionManager:

    current_user_id = None

    current_username = None

    current_role = None

    login_time = None

    @classmethod
    def create_session(
        cls,
        user_id,
        username,
        role
    ):

        cls.current_user_id = user_id
        cls.current_username = username
        cls.current_role = role

    @classmethod
    def clear_session(cls):

        cls.current_user_id = None
        cls.current_username = None
        cls.current_role = None