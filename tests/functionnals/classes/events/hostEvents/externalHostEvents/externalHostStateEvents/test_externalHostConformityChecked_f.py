"""extra import"""
import unittest

"""core imports"""
from classes.events.hostEvents.externalHostEvents.externalHostStateEvents.externalHostConformityChecked import *
from tests.commons.commonTargetEventTests_f import *

class Test_externalHostConformityChecked_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ExternalHostConformityChecked

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ExternalHostConformityChecked
    target = ExternalHostTarget()
