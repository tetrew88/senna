"""extra import"""
import unittest

"""core imports"""
from classes.events.networkClientEvents.networkClientOperationEvents.networkClientStarted import *
from tests.commons.commonTargetEventTests_s import *

class Test_networkClientStarted_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the NetworkClientStarted

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = NetworkClientStarted
    target = NetworkClientTarget()
