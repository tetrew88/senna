"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.domicileErrors.domicileTagsErrors.domicileTagsError import *
from tests.commons.commonTargetEventTests_f import *

class Test_domicileTagsError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the DomicileTagsError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = DomicileTagsError
    target = DomicileTarget()