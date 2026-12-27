"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.classErrors.classMetadataErrors.failedUpdateClassIdentity import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedUpdateClassIdentity_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedUpdateClassIdentity

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedUpdateClassIdentity
    target = MainClassTarget()
