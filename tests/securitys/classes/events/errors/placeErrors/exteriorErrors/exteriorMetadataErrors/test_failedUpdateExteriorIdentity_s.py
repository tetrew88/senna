"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.placeErrors.exteriorErrors.exteriorMetadataErrors.failedUpdateExteriorIdentity import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedUpdateExteriorIdentity_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedUpdateExteriorIdentity

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedUpdateExteriorIdentity
    target = ExteriorTarget()