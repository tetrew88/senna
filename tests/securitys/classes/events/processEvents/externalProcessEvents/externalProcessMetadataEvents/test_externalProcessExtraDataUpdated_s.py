"""extra import"""
import unittest

"""core imports"""
from classes.events.processEvents.externalProcessEvents.externalProcessMetadataEvents.externalProcessExtraDataUpdated import *
from tests.commons.commonTargetEventTests_s import *

class Test_externalProcessExtraDataUpdated_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ExternalProcessExtraDataUpdated

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ExternalProcessExtraDataUpdated
    target = ExternalProcessTarget()
