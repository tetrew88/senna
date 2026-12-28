"""extra import"""
import unittest

"""core imports"""
from classes.events.processEvents.sennaProcessEvents.sennaProcessMetadataEvents.sennaProcessExtraDataUpdated import *
from tests.commons.commonTargetEventTests_f import *

class Test_sennaProcessExtraDataUpdated_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the SennaProcessExtraDataUpdated

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = SennaProcessExtraDataUpdated
    target = SennaProcessTarget()
