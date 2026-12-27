"""extra import"""
import unittest

"""core imports"""
from classes.events.networkServerEvents.networkServerOperationEvents.networkServerStarted import *
from tests.commons.commonTargetEventTests_f import *

class Test_networkServerStarted_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the NetworkServerStarted

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = NetworkServerStarted
    target = NetworkServerTarget()
