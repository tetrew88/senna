"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.applicationErrors.applicationMetadataErrors.applicationMetadataError import *
from tests.commons.commonTargetEventTests_f import *

class Test_applicationMetadataError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ApplicationMetadataError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ApplicationMetadataError
    target = ApplicationTarget()
