"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.placeErrors.exteriorErrors.exteriorMetadataErrors.failedUpdateExteriorIdentity import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedUpdateExteriorIdentity_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedUpdateExteriorIdentity

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedUpdateExteriorIdentity
    target = ExteriorTarget()