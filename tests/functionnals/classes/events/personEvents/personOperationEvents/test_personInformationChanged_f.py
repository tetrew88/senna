"""extra import"""
import unittest

"""core imports"""
from classes.events.personEvents.personOperationEvents.personInformationChanged import *
from tests.commons.commonTargetEventTests_f import *

class Test_personInformationChanged_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the PersonInformationChanged

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = PersonInformationChanged
    target = PersonTarget()
