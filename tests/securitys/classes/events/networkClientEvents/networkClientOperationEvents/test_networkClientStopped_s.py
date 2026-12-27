"""extra import"""
import unittest

"""core imports"""
from classes.events.networkClientEvents.networkClientOperationEvents.networkClientStopped import *
from tests.commons.commonTargetEventTests_s import *

class Test_networkClientStopped_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the NetworkClientStopped

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = NetworkClientStopped
    target = NetworkClientTarget()
