"""extra import"""
import unittest

"""core imports"""
from classes.events.serverClientEvents.serverClientSerializationEvents.serverClientDeserialized import *
from tests.commons.commonTargetEventTests_s import *

class Test_serverClientDeserialized_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ServerClientDeserialized

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ServerClientDeserialized
    target = ServerClientTarget()
