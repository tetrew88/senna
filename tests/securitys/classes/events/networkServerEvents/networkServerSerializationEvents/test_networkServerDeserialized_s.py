"""extra import"""
import unittest

"""core imports"""
from classes.events.networkServerEvents.networkServerSerializationEvents.networkServerDeserialized import *
from tests.commons.commonTargetEventTests_s import *

class Test_networkServerDeserialized_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the NetworkServerDeserialized

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = NetworkServerDeserialized
    target = NetworkServerTarget()
