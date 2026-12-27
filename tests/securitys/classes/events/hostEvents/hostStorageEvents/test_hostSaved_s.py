"""extra import"""
import unittest

"""core imports"""
from classes.events.hostEvents.hostStorageEvents.hostSaved import *
from tests.commons.commonTargetEventTests_s import *

class Test_hostSaved_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the HostSaved

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = HostSaved
    target = HostTarget()
