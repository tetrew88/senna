"""extra import"""
import unittest

"""core imports"""
from classes.events.networkClientEvents.networkClientStateEvents.networkClientPriorityChanged import *
from tests.commons.commonTargetEventTests_f import *

class Test_networkClientPriorityChanged_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the NetworkClientPriorityChanged

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = NetworkClientPriorityChanged
    target = NetworkClientTarget()
