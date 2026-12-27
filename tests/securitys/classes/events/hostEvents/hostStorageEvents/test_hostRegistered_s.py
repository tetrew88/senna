"""extra import"""
import unittest

"""core imports"""
from classes.events.hostEvents.hostStorageEvents.hostRegistered import *
from tests.commons.commonTargetEventTests_s import *

class Test_hostRegistered_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the HostRegistered

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = HostRegistered
    target = HostTarget()
