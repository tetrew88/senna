"""extra import"""
import unittest

"""core imports"""
from classes.events.systemEvents.systemMetadataEvents.systemExtraDataUpdated import *
from tests.commons.commonTargetEventTests_f import *

class Test_systemExtraDataUpdated_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the SystemExtraDataUpdated

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = SystemExtraDataUpdated
    target = SystemTarget()
