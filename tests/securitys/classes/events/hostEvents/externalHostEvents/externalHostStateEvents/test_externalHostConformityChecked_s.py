"""extra import"""
import unittest

"""core imports"""
from classes.events.hostEvents.externalHostEvents.externalHostStateEvents.externalHostConformityChecked import *
from tests.commons.commonTargetEventTests_s import *

class Test_externalHostConformityChecked_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ExternalHostConformityChecked

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ExternalHostConformityChecked
    target = ExternalHostTarget()
