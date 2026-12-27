"""extra import"""
import unittest

"""core imports"""
from classes.events.serverClientEvents.serverClientMetadataEvents.serverClientIdentityUpdated import *
from tests.commons.commonTargetEventTests_s import *

class Test_serverClientIdentityUpdated_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ServerClientIdentityUpdated

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ServerClientIdentityUpdated
    target = ServerClientTarget()
