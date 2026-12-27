"""extra import"""
import unittest

"""core imports"""
from classes.events.hostEvents.hostStorageEvents.hostStorageEvent import *
from tests.commons.commonTargetEventTests_f import *

class Test_hostStorageEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the HostStorageEvent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = HostStorageEvent
    target = HostTarget()
