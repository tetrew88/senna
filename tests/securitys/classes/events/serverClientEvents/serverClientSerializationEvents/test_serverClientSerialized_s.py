"""extra import"""
import unittest

"""core imports"""
from classes.events.serverClientEvents.serverClientSerializationEvents.serverClientSerialized import *
from tests.commons.commonTargetEventTests_s import *

class Test_serverClientSerialized_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ServerClientSerialized

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ServerClientSerialized
    target = ServerClientTarget()
