"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.domicileErrors.domicileStorageErrors.domicileStorageError import *
from tests.commons.commonTargetEventTests_f import *

class Test_domicileStorageError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the DomicileStorageError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = DomicileStorageError
    target = DomicileTarget()