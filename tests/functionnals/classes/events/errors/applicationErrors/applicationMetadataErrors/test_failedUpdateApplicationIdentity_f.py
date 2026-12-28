"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.applicationErrors.applicationMetadataErrors.failedUpdateApplicationIdentity import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedUpdateApplicationIdentity_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedUpdateApplicationIdentity

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedUpdateApplicationIdentity
    target = ApplicationTarget()
