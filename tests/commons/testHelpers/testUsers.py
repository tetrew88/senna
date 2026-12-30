"""
    tools shared by the tests of the accounts: temporary folder, fast fingerprints of passwords
"""

"""extra import"""
import os
import shutil
import tempfile
import time
from unittest import mock

"""core imports"""
from classes.networks.networkClient import NetworkClient
from classes.networks.networkServer import NetworkServer
from classes.tools.passwordTools import passwordTool as passwordToolModule
from classes.users.userStorages.encryptedUserStorage import EncryptedUserStorage
from classes.users.userIdentifiers.userClient import UserClient
from classes.users.userIdentifiers.userManager import UserManager
from classes.users.userServer import UserServer

# passwords and key only used by these tests
PASSWORD = "motdepasse-un"
OTHER_PASSWORD = "motdepasse-deux"
NETWORK_KEY = "cle-du-reseau-des-tests-0123456789"

class UsersTests:
    """
        mother of the tests which use accounts

            the fingerprints of the passwords are fast during the tests: their real cost is tested by the tests of PasswordTool
    """
    def setUp(self):
        self.directory = tempfile.mkdtemp()
        self.addCleanup(shutil.rmtree, self.directory, ignore_errors=True)

        for name, value in [("PASSWORD_HASH_COST", 4), ("PASSWORD_HASH_PASSES", 1)]:
            patch = mock.patch.object(passwordToolModule, name, value)
            patch.start()
            self.addCleanup(patch.stop)

    def create_storage(self, isOpened: bool = True):
        """
            method used for create a storage in the temporary folder
        """
        storage = EncryptedUserStorage(storagePath=os.path.join(self.directory, "users", "users.sen"), readOnly=False)

        if isOpened:
            assert storage.open() == True

        return storage

    def create_manager(self, managerClass: type = UserManager):
        """
            method used for create a manager with an administrator (tetrew) and a guest (lea), it keeps its events in receivedEvents
        """
        self.receivedEvents = []
        manager = managerClass(logFilePath=os.path.join(self.directory, "logs", "users.log"), readOnly=False)
        manager.on_event = self.receivedEvents.append
        assert manager.open(self.create_storage()) == True
        assert manager.create_first_administrator("tetrew", PASSWORD) == True
        assert manager.create_user("lea", OTHER_PASSWORD) == True

        return manager

    def get_events_names(self):
        """
            method used for get the names of the classes of the received events, then forget them
        """
        names = [type(event).__name__ for event in self.receivedEvents]
        self.receivedEvents.clear()

        return names

    def start_network(self, manager: UserManager, clientName: str = "media"):
        """
            method used for create a server which answers with the manager, and a client which asks it
        """
        userServer = UserServer(readOnly=False)
        userClient = UserClient(readOnly=False)

        class HomeServer(NetworkServer):
            def on_message(self, message):
                userServer.receive_message(message)

        class MediaClient(NetworkClient):
            def on_message(self, message):
                userClient.receive_message(message)

        self.networkServer = HomeServer(networkServerName="homeAutomationSystem", networkServerPort=0, readOnly=False)
        assert self.networkServer.start(NETWORK_KEY) == True
        self.addCleanup(self.networkServer.stop)
        self.networkClient = MediaClient(networkClientName=clientName, networkClientServerName="homeAutomationSystem", networkClientServerPort=self.networkServer.networkServerListenedPort, readOnly=False)
        assert self.networkClient.start(NETWORK_KEY) == True
        self.addCleanup(self.networkClient.stop)
        assert self.networkClient.wait_connection(10) == True
        assert userServer.start(manager, self.networkServer) == True
        self.addCleanup(userServer.stop)
        assert userClient.start(self.networkClient) == True

        return userServer, userClient
