"""extra import"""
import unittest

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.systemComponentMetadataEvents.systemComponentExtraDataUpdated import *
from tests.commons.commonTargetEventTests_f import *

class Test_systemComponentExtraDataUpdated_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the SystemComponentExtraDataUpdated

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = SystemComponentExtraDataUpdated
    target = SystemComponentTarget()
