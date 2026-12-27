"""extra import"""
import unittest

"""core imports"""
from classes.events.networkClientEvents.networkClientOperationEvents.networkClientOperationEvent import *
from tests.commons.commonTargetEventTests_f import *

class Test_networkClientOperationEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the NetworkClientOperationEvent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = NetworkClientOperationEvent
    target = NetworkClientTarget()
