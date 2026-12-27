"""extra import"""
import unittest

"""core imports"""
from classes.events.networkServerEvents.networkServerOperationEvents.networkServerOperationEvent import *
from tests.commons.commonTargetEventTests_f import *

class Test_networkServerOperationEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the NetworkServerOperationEvent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = NetworkServerOperationEvent
    target = NetworkServerTarget()
