"""extra import"""
import unittest

"""core imports"""
from classes.events.networkServerEvents.networkServerLifeCycleEvents.networkServerUpdated import *
from tests.commons.commonTargetEventTests_f import *

class Test_networkServerUpdated_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the NetworkServerUpdated

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = NetworkServerUpdated
    target = NetworkServerTarget()
