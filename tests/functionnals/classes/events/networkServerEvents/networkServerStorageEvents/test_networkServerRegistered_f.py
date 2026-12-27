"""extra import"""
import unittest

"""core imports"""
from classes.events.networkServerEvents.networkServerStorageEvents.networkServerRegistered import *
from tests.commons.commonTargetEventTests_f import *

class Test_networkServerRegistered_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the NetworkServerRegistered

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = NetworkServerRegistered
    target = NetworkServerTarget()
