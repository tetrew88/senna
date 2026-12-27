"""extra import"""
import unittest

"""core imports"""
from classes.events.networkServerEvents.networkServerOperationEvents.networkServerStopped import *
from tests.commons.commonTargetEventTests_f import *

class Test_networkServerStopped_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the NetworkServerStopped

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = NetworkServerStopped
    target = NetworkServerTarget()
