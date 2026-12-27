"""extra import"""
import unittest

"""core imports"""
from classes.events.networkServerEvents.networkServerStorageEvents.networkServerUnregistered import *
from tests.commons.commonTargetEventTests_f import *

class Test_networkServerUnregistered_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the NetworkServerUnregistered

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = NetworkServerUnregistered
    target = NetworkServerTarget()
