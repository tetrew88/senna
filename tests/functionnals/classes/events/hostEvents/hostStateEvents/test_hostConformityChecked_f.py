"""extra import"""
import unittest

"""core imports"""
from classes.events.hostEvents.hostStateEvents.hostConformityChecked import *
from tests.commons.commonTargetEventTests_f import *

class Test_hostConformityChecked_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the HostConformityChecked

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = HostConformityChecked
    target = HostTarget()
