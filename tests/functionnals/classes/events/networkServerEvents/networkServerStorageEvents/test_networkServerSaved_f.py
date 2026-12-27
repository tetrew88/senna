"""extra import"""
import unittest

"""core imports"""
from classes.events.networkServerEvents.networkServerStorageEvents.networkServerSaved import *
from tests.commons.commonTargetEventTests_f import *

class Test_networkServerSaved_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the NetworkServerSaved

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = NetworkServerSaved
    target = NetworkServerTarget()
