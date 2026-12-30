"""extra import"""
import unittest

"""core imports"""
from classes.events.domicileEvents.domicileMetadataEvents.domicileExtraDataUpdated import *
from tests.commons.commonTargetEventTests_f import *

class Test_domicileExtraDataUpdated_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the DomicileExtraDataUpdated

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = DomicileExtraDataUpdated
    target = DomicileTarget()