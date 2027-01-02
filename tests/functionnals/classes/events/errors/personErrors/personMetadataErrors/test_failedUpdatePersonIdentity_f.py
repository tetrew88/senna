"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.personErrors.personMetadataErrors.failedUpdatePersonIdentity import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedUpdatePersonIdentity_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedUpdatePersonIdentity

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedUpdatePersonIdentity
    target = PersonTarget()
