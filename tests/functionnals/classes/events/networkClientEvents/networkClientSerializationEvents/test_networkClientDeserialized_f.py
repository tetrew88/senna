"""extra import"""
import unittest

"""core imports"""
from classes.events.networkClientEvents.networkClientSerializationEvents.networkClientDeserialized import *
from tests.commons.commonTargetEventTests_f import *

class Test_networkClientDeserialized_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the NetworkClientDeserialized

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = NetworkClientDeserialized
    target = NetworkClientTarget()
