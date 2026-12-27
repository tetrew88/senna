"""extra import"""
import unittest

"""core imports"""
from classes.events.hostEvents.hostStorageEvents.hostLoaded import *
from tests.commons.commonTargetEventTests_f import *

class Test_hostLoaded_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the HostLoaded

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = HostLoaded
    target = HostTarget()
