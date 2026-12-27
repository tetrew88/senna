"""extra import"""
import unittest

"""core imports"""
from classes.events.networkClientEvents.networkClientSerializationEvents.networkClientSerialized import *
from tests.commons.commonTargetEventTests_f import *

class Test_networkClientSerialized_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the NetworkClientSerialized

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = NetworkClientSerialized
    target = NetworkClientTarget()
