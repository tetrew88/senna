"""extra import"""
import unittest

"""core imports"""
from classes.events.hostEvents.hostStorageEvents.hostUnregistered import *
from tests.commons.commonTargetEventTests_s import *

class Test_hostUnregistered_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the HostUnregistered

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = HostUnregistered
    target = HostTarget()
