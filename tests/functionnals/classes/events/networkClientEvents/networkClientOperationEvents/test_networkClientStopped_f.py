"""extra import"""
import unittest

"""core imports"""
from classes.events.networkClientEvents.networkClientOperationEvents.networkClientStopped import *
from tests.commons.commonTargetEventTests_f import *

class Test_networkClientStopped_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the NetworkClientStopped

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = NetworkClientStopped
    target = NetworkClientTarget()
