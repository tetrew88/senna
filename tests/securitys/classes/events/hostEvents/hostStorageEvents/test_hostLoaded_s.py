"""extra import"""
import unittest

"""core imports"""
from classes.events.hostEvents.hostStorageEvents.hostLoaded import *
from tests.commons.commonTargetEventTests_s import *

class Test_hostLoaded_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the HostLoaded

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = HostLoaded
    target = HostTarget()
