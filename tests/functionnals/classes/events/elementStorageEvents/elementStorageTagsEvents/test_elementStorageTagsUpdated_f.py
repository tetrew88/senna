"""extra import"""
import unittest

"""core imports"""
from classes.events.elementStorageEvents.elementStorageTagsEvents.elementStorageTagsUpdated import *
from tests.commons.commonTargetEventTests_f import *

class Test_elementStorageTagsUpdated_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ElementStorageTagsUpdated

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ElementStorageTagsUpdated
    target = ElementStorageTarget()