"""extra import"""
import unittest

"""core imports"""
from classes.events.hostEvents.hostStateEvents.hostModificationDenied import *
from tests.commons.commonTargetEventTests_f import *

class Test_hostModificationDenied_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the HostModificationDenied

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = HostModificationDenied
    target = HostTarget()
