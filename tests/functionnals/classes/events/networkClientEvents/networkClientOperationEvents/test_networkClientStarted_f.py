"""extra import"""
import unittest

"""core imports"""
from classes.events.networkClientEvents.networkClientOperationEvents.networkClientStarted import *
from tests.commons.commonTargetEventTests_f import *

class Test_networkClientStarted_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the NetworkClientStarted

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = NetworkClientStarted
    target = NetworkClientTarget()
