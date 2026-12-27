"""extra import"""
import unittest

"""core imports"""
from classes.events.networkClientEvents.networkClientOperationEvents.networkClientConnected import *
from tests.commons.commonTargetEventTests_f import *

class Test_networkClientConnected_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the NetworkClientConnected

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = NetworkClientConnected
    target = NetworkClientTarget()
