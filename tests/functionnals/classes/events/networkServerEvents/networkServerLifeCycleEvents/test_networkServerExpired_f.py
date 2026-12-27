"""extra import"""
import unittest

"""core imports"""
from classes.events.networkServerEvents.networkServerLifeCycleEvents.networkServerExpired import *
from tests.commons.commonTargetEventTests_f import *

class Test_networkServerExpired_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the NetworkServerExpired

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = NetworkServerExpired
    target = NetworkServerTarget()
