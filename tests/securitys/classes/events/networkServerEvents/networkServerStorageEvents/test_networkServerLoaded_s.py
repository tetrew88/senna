"""extra import"""
import unittest

"""core imports"""
from classes.events.networkServerEvents.networkServerStorageEvents.networkServerLoaded import *
from tests.commons.commonTargetEventTests_s import *

class Test_networkServerLoaded_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the NetworkServerLoaded

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = NetworkServerLoaded
    target = NetworkServerTarget()
