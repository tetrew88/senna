"""extra import"""
import unittest

"""core imports"""
from classes.events.elementStorageEvents.elementStorageMetadataEvents.elementStorageExtraDataUpdated import *
from tests.commons.commonTargetEventTests_f import *

class Test_elementStorageExtraDataUpdated_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ElementStorageExtraDataUpdated

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ElementStorageExtraDataUpdated
    target = ElementStorageTarget()