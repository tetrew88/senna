"""extra import"""
import unittest

"""core imports"""
from classes.events.networkServerEvents.networkServerLifeCycleEvents.networkServerCloned import *
from tests.commons.commonTargetEventTests_f import *

class Test_networkServerCloned_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the NetworkServerCloned

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = NetworkServerCloned
    target = NetworkServerTarget()
