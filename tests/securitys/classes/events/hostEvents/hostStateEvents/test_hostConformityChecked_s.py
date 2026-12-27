"""extra import"""
import unittest

"""core imports"""
from classes.events.hostEvents.hostStateEvents.hostConformityChecked import *
from tests.commons.commonTargetEventTests_s import *

class Test_hostConformityChecked_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the HostConformityChecked

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = HostConformityChecked
    target = HostTarget()
