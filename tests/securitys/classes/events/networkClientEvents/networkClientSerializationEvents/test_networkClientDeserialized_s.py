"""extra import"""
import unittest

"""core imports"""
from classes.events.networkClientEvents.networkClientSerializationEvents.networkClientDeserialized import *
from tests.commons.commonTargetEventTests_s import *

class Test_networkClientDeserialized_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the NetworkClientDeserialized

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = NetworkClientDeserialized
    target = NetworkClientTarget()
