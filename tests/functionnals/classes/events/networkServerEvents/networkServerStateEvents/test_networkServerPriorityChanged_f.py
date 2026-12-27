"""extra import"""
import unittest

"""core imports"""
from classes.events.networkServerEvents.networkServerStateEvents.networkServerPriorityChanged import *
from tests.commons.commonTargetEventTests_f import *

class Test_networkServerPriorityChanged_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the NetworkServerPriorityChanged

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = NetworkServerPriorityChanged
    target = NetworkServerTarget()
