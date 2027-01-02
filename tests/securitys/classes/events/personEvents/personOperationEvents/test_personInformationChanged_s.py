"""extra import"""
import unittest

"""core imports"""
from classes.events.personEvents.personOperationEvents.personInformationChanged import *
from tests.commons.commonTargetEventTests_s import *

class Test_personInformationChanged_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the PersonInformationChanged

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = PersonInformationChanged
    target = PersonTarget()
