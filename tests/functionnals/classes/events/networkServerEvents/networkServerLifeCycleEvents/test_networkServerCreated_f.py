"""extra import"""
import unittest

"""core imports"""
from classes.events.networkServerEvents.networkServerLifeCycleEvents.networkServerCreated import *
from tests.commons.commonTargetEventTests_f import *

class Test_networkServerCreated_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the NetworkServerCreated

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = NetworkServerCreated
    target = NetworkServerTarget()
