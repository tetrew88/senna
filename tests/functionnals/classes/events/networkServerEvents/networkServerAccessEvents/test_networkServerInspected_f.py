"""extra import"""
import unittest

"""core imports"""
from classes.events.networkServerEvents.networkServerAccessEvents.networkServerInspected import *
from tests.commons.commonTargetEventTests_f import *

class Test_networkServerInspected_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the NetworkServerInspected

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = NetworkServerInspected
    target = NetworkServerTarget()
