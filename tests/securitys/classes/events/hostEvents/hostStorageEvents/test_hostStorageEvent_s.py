"""extra import"""
import unittest

"""core imports"""
from classes.events.hostEvents.hostStorageEvents.hostStorageEvent import *
from tests.commons.commonTargetEventTests_s import *

class Test_hostStorageEvent_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the HostStorageEvent

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = HostStorageEvent
    target = HostTarget()
