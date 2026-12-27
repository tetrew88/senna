"""extra import"""
import unittest

"""core imports"""
from classes.events.serverClientEvents.serverClientMetadataEvents.serverClientIdentityUpdated import *
from tests.commons.commonTargetEventTests_f import *

class Test_serverClientIdentityUpdated_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ServerClientIdentityUpdated

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ServerClientIdentityUpdated
    target = ServerClientTarget()
