"""extra import"""
import unittest

"""core imports"""
from classes.events.networkServerEvents.networkServerStorageEvents.networkServerLoaded import *
from tests.commons.commonTargetEventTests_f import *

class Test_networkServerLoaded_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the NetworkServerLoaded

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = NetworkServerLoaded
    target = NetworkServerTarget()
