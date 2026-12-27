"""extra import"""
import unittest

"""core imports"""
from classes.events.hostEvents.hostStorageEvents.hostSaved import *
from tests.commons.commonTargetEventTests_f import *

class Test_hostSaved_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the HostSaved

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = HostSaved
    target = HostTarget()
