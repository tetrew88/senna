"""extra import"""
import unittest

"""core imports"""
from classes.events.networkClientEvents.networkClientOperationEvents.networkClientDisconnected import *
from tests.commons.commonTargetEventTests_f import *

class Test_networkClientDisconnected_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the NetworkClientDisconnected

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = NetworkClientDisconnected
    target = NetworkClientTarget()
