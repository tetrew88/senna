"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.domicileErrors.domicileMetadataErrors.failedUpdateDomicileSourceName import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedUpdateDomicileSourceName_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedUpdateDomicileSourceName

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedUpdateDomicileSourceName
    target = DomicileTarget()