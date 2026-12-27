"""extra import"""
import unittest

"""core imports"""
from classes.events.networkServerEvents.networkServerStateEvents.networkServerStateChanged import *
from tests.commons.commonTargetEventTests_f import *

class Test_networkServerStateChanged_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the NetworkServerStateChanged

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = NetworkServerStateChanged
    target = NetworkServerTarget()
