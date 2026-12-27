"""extra import"""
import unittest

"""core imports"""
from classes.events.networkClientEvents.networkClientSerializationEvents.networkClientSerialized import *
from tests.commons.commonTargetEventTests_s import *

class Test_networkClientSerialized_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the NetworkClientSerialized

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = NetworkClientSerialized
    target = NetworkClientTarget()
